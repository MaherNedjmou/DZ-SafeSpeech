import React from 'react';
import { Pie } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    ArcElement,
    Tooltip,
    Legend,
} from 'chart.js';

ChartJS.register(ArcElement, Tooltip, Legend);

const data = {
    labels: ['Hate Speech', 'No Hate Speech'],
    datasets: [
        {
            data: [40, 60],
            backgroundColor: ['#FF6347', '#32CD32'],
            hoverOffset: 4,
        },
    ],
};

const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
        legend: {
            position: 'bottom',
        },
    },
};

const PieChart = () => {
    return (
        <div style={{ width: '300px', height: '300px', margin: 'auto' }}>
            <Pie data={data} options={options} />
        </div>
    );
};

export default PieChart;
